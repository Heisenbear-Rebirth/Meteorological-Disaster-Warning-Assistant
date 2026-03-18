import sys
import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent
from tools.crawler import fetch_global_weather_report, fetch_disaster_warnings, fetch_typhoon_data

# 初始化符合 Model Context Protocol (MCP) 的服务端实例
app = Server("Meteorological-Disaster-Warning-MCP")

@app.list_tools()
async def list_tools() -> list[Tool]:
    """列出此MCP服务器公开支持的所有数据抓取工具"""
    return [
        Tool(
            name="get_global_weather_report",
            description="抓取最新的全球灾害性天气监测月报数据，用于大模型宏观气象分析。",
            inputSchema={
                "type": "object",
                "properties": {},
            }
        ),
        Tool(
            name="get_disaster_warnings",
            description="抓取最新的中国国内气象灾害预警数据，提取暴雨、大风等突发预警。",
            inputSchema={
                "type": "object",
                "properties": {},
            }
        ),
        Tool(
            name="get_typhoon_data",
            description="抓取当前网上的实时台风动态数据，用于路径和风险评估。",
            inputSchema={
                "type": "object",
                "properties": {},
            }
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """
    处理模型客户端发起的工具调用请求。
    此回调会将网络结构化的抓取封装为通用文本回传给连接了该 MCP 服务的客户端。
    """
    if name == "get_global_weather_report":
        data = await fetch_global_weather_report()
        return [TextContent(type="text", text=data)]
    
    elif name == "get_disaster_warnings":
        data = await fetch_disaster_warnings()
        return [TextContent(type="text", text=data)]
        
    elif name == "get_typhoon_data":
        data = await fetch_typhoon_data()
        return [TextContent(type="text", text=data)]
        
    raise ValueError(f"MCP 端点未找到工具: {name}")

async def run():
    print("MCP Server for Meteorological Data initialized. Connect via stdio.", file=sys.stderr)
    async with stdio_server() as (read_stream, write_stream):
        # 运行 MCP 标准输入输出管道，接受来自平台（如 Dify/Coze 等）的模型代理端调用
        await app.run(read_stream, write_stream, app.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(run())
