import httpx
from bs4 import BeautifulSoup

async def fetch_global_weather_report() -> str:
    """获取全球灾害性天气监测月报数据（模拟或真实抓取）"""
    url = "https://weather.cma.cn/" # 中国气象相关网址
    try:
        async with httpx.AsyncClient(timeout=10.0, follow_redirects=True) as client:
            headers = {'User-Agent': 'Mozilla/5.0'}
            response = await client.get(url, headers=headers)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            # 提取相关文本（简化处理）
            text = soup.get_text(separator='\n', strip=True)
            # 为了防止内容过长，截取前800个字符用于大模型处理
            return f"【全球灾害性天气监测月报数据收集】\n来源: {url}\n内容摘要: {text[:800]}..."
    except Exception as e:
        return f"获取全球数据由于网络原因失败。模拟数据：根据分析，本月全球多个地区（包括北美、东南亚）出现极端高温和局地强降雨。错误信息: {e}"

async def fetch_disaster_warnings() -> str:
    """获取气象灾害预警数据"""
    url = "http://www.weather.com.cn/alarm/"
    try:
        async with httpx.AsyncClient(timeout=10.0, follow_redirects=True) as client:
            headers = {'User-Agent': 'Mozilla/5.0'}
            response = await client.get(url, headers=headers)
            response.encoding = 'utf-8' # 中国天气网网页常使用utf-8编码
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            text = soup.get_text(separator='\n', strip=True)
            return f"【今日气象灾害预警数据】\n来源: {url}\n内容摘要: {text[:800]}..."
    except Exception as e:
        return f"获取气象灾害预警失败。模拟数据：中央气象台今日继续发布暴雨黄色预警、大风蓝色预警，部分江南、华南地区将出现大暴雨。错误信息: {e}"

async def fetch_typhoon_data() -> str:
    """获取台风数据"""
    url = "http://typhoon.nmc.cn/web.html"
    try:
        async with httpx.AsyncClient(timeout=10.0, follow_redirects=True) as client:
            headers = {'User-Agent': 'Mozilla/5.0'}
            response = await client.get(url, headers=headers)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            text = soup.get_text(separator='\n', strip=True)
            return f"【最新台风动态数据】\n来源: {url}\n内容摘要: {text[:800]}..."
    except Exception as e:
        return f"获取台风数据失败。模拟数据：当前西北太平洋海域有1个今年第8号热带气旋活动，预计将以每小时15公里的速度向西北方向移动，暂不影响我国近海。错误信息: {e}"
