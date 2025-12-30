/**
 * Cloudflare Workers - 电影播放日程订阅系统
 * 
 * 提供 API 端点：
 * - /api/movies - 获取电影列表
 * - /calendar.ics - 生成 ICS 日历文件
 */

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    
    // CORS headers
    const corsHeaders = {
      'Access-Control-Allow-Origin': '*',
      'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type',
    };

    // Handle CORS preflight
    if (request.method === 'OPTIONS') {
      return new Response(null, { headers: corsHeaders });
    }

    try {
      // 路由处理
      if (url.pathname === '/api/movies') {
        return handleMovies(env, corsHeaders);
      }
      
      if (url.pathname === '/calendar.ics') {
        return handleCalendar(env, corsHeaders);
      }
      
      // 404
      return new Response('Not Found', { 
        status: 404,
        headers: corsHeaders 
      });
      
    } catch (error) {
      return new Response(JSON.stringify({ 
        error: error.message 
      }), {
        status: 500,
        headers: {
          ...corsHeaders,
          'Content-Type': 'application/json'
        }
      });
    }
  }
};

/**
 * 处理电影列表 API
 */
async function handleMovies(env, corsHeaders) {
  try {
    // 从 KV 存储读取电影数据
    const moviesData = await env.MOVIES_KV.get('movies', { type: 'json' });
    
    if (!moviesData || !moviesData.movies) {
      return new Response(JSON.stringify({
        total: 0,
        movies: []
      }), {
        headers: {
          ...corsHeaders,
          'Content-Type': 'application/json; charset=utf-8'
        }
      });
    }
    
    const movies = moviesData.movies;
    
    return new Response(JSON.stringify({
      total: movies.length,
      movies: movies
    }), {
      headers: {
        ...corsHeaders,
        'Content-Type': 'application/json; charset=utf-8'
      }
    });
    
  } catch (error) {
    console.error('Error loading movies:', error);
    throw new Error('加载电影数据失败');
  }
}

/**
 * 处理日历 ICS 文件生成
 */
async function handleCalendar(env, corsHeaders) {
  try {
    // 从 KV 存储读取电影数据
    const moviesData = await env.MOVIES_KV.get('movies', { type: 'json' });
    
    if (!moviesData || !moviesData.movies) {
      throw new Error('没有找到电影数据');
    }
    
    const movies = moviesData.movies;
    
    // 生成 ICS 内容
    const ics = generateICS(movies);
    
    return new Response(ics, {
      headers: {
        ...corsHeaders,
        'Content-Type': 'text/calendar; charset=utf-8',
        'Content-Disposition': 'attachment; filename="movies.ics"'
      }
    });
    
  } catch (error) {
    console.error('Error generating calendar:', error);
    throw new Error('生成日历文件失败');
  }
}

/**
 * 生成 ICS 日历文件内容
 */
function generateICS(movies) {
  let ics = [
    'BEGIN:VCALENDAR',
    'VERSION:2.0',
    'PRODID:-//Movie Calendar//EN',
    'CALSCALE:GREGORIAN',
    'METHOD:PUBLISH',
    'X-WR-CALNAME:电影播放日程',
    'X-WR-TIMEZONE:Asia/Shanghai',
    'X-WR-CALDESC:电影播放日程订阅'
  ];

  movies.forEach(movie => {
    const event = [
      'BEGIN:VEVENT',
      `UID:${movie.id}@movie-calendar`,
      `DTSTAMP:${formatDateForICS(new Date())}`,
      `DTSTART:${formatDateForICS(movie.start)}`,
      `DTEND:${formatDateForICS(movie.end)}`,
      `SUMMARY:${escapeICS(movie.title)}`,
    ];

    // 添加可选字段
    if (movie.location) {
      event.push(`LOCATION:${escapeICS(movie.location)}`);
    }

    // 构建描述
    let description = [];
    if (movie.platform) {
      description.push(`平台: ${movie.platform}`);
    }
    if (movie.link) {
      description.push(`链接: ${movie.link}`);
    }
    if (movie.note) {
      description.push(`备注: ${movie.note}`);
    }
    if (description.length > 0) {
      event.push(`DESCRIPTION:${escapeICS(description.join('\\n'))}`);
    }

    if (movie.link) {
      event.push(`URL:${movie.link}`);
    }

    event.push('STATUS:CONFIRMED');
    event.push('END:VEVENT');

    ics.push(...event);
  });

  ics.push('END:VCALENDAR');

  return ics.join('\r\n');
}

/**
 * 格式化日期为 ICS 格式
 */
function formatDateForICS(dateInput) {
  let date;
  
  if (typeof dateInput === 'string') {
    date = new Date(dateInput);
  } else {
    date = dateInput;
  }

  // 转换为 UTC 并格式化为 ISO 8601 格式
  const year = date.getUTCFullYear();
  const month = String(date.getUTCMonth() + 1).padStart(2, '0');
  const day = String(date.getUTCDate()).padStart(2, '0');
  const hours = String(date.getUTCHours()).padStart(2, '0');
  const minutes = String(date.getUTCMinutes()).padStart(2, '0');
  const seconds = String(date.getUTCSeconds()).padStart(2, '0');

  return `${year}${month}${day}T${hours}${minutes}${seconds}Z`;
}

/**
 * 转义 ICS 特殊字符
 */
function escapeICS(text) {
  if (!text) return '';
  
  return text
    .replace(/\\/g, '\\\\')
    .replace(/;/g, '\\;')
    .replace(/,/g, '\\,')
    .replace(/\n/g, '\\n')
    .replace(/\r/g, '');
}
