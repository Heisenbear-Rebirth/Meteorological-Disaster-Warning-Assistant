import asyncio
import time
from tools.crawler import fetch_global_weather_report, fetch_disaster_warnings, fetch_typhoon_data
from llm.deepseek_client import process_with_deepseek

async def global_weather_node():
    print("▶ [分支1] 开始：抓取全球灾害性天气监测月报...")
    data = await fetch_global_weather_report()
    print("◀ [分支1] 完成：全球灾害数据已抓取，准备进行大模型整理")
    
    print("▶ [分支1-LLM] 调用 DeepSeek 进行全球灾害性天气整理...")
    prompt = f"请整理以下全球灾害性天气监测月报数据，提取关键异常天气事件（字数控制在150字左右）：\n{data}"
    summary = await process_with_deepseek(prompt)
    print("◀ [分支1-LLM] 完成：全球灾害性天气整理完毕")
    return summary

async def disaster_warnings_node():
    print("▶ [分支2] 开始：抓取国内气象灾害预警数据...")
    data = await fetch_disaster_warnings()
    print("◀ [分支2] 完成：气象灾害预警已抓取，准备进行大模型整理")
    
    print("▶ [分支2-LLM] 调用 DeepSeek 进行气象灾害预警整理...")
    prompt = f"请整理以下中国国内气象灾害预警数据，突出高风险区域和灾害类型（字数控制在150字左右）：\n{data}"
    summary = await process_with_deepseek(prompt)
    print("◀ [分支2-LLM] 完成：气象灾害预警整理完毕")
    return summary

async def typhoon_node():
    print("▶ [分支3] 开始：抓取台风动态数据...")
    data = await fetch_typhoon_data()
    print("◀ [分支3] 完成：台风动态数据已抓取，准备进行大模型整理")
    
    print("▶ [分支3-LLM] 调用 DeepSeek 进行台风数据整理...")
    prompt = f"请整理以下台风数据，概括当前台风的名称、位置及预计影响（字数控制在150字左右）：\n{data}"
    summary = await process_with_deepseek(prompt)
    print("◀ [分支3-LLM] 完成：台风数据整理完毕")
    return summary

async def main():
    print("="*60)
    print(" 智能工作流启动：气象灾害预警多源数据采集与分析分析处理")
    print("="*60 + "\n")
    
    start_time = time.time()
    
    # 步骤1 & 2：并行运行三个流程分支（抓取 + LLM整理）
    # 这一步精确对应工作流画布中的三条并行连线
    print("【阶段一：并行任务执行中...】")
    results = await asyncio.gather(
        global_weather_node(),
        disaster_warnings_node(),
        typhoon_node()
    )
    
    # 获取三条分支输出结果
    global_summary, warning_summary, typhoon_summary = results
    
    # 步骤3：结果汇总，触发最终的结束处理节点
    print("\n【阶段二：执行结果汇总】")
    print("▶ [汇总节点] 开始将三个大模型子节点的输出，汇总生成最终报告...")
    
    final_prompt = f"""
    请将以下三个气象维度的最新分析结果，汇总并输出一份专业、结构化的【综合气象灾害预警报告】：

    [分项输入数据]
    1. 全球灾害性天气监测概况：
    {global_summary}
    
    2. 国内气象灾害预警处理结果：
    {warning_summary}
    
    3. 全球及周边台风动态整理：
    {typhoon_summary}
    
    [输出要求]
    1. 报告必须包含：明确主标题、总体风险概述、地区具体预警、台风影响分析。
    2. 最后需要给出对民众和相关防灾部门的【通用防灾行动建议】（如：储备物资、停止户外作业等）。
    3. 风格应正式且严肃，类似国家防总或气象台发布的官方红头文件报告风格。
    """
    
    final_report = await process_with_deepseek(final_prompt, system_message="你是国家气候中心的首席气象预报员，正在撰写面向公众和管理者的决策报告。")
    print("◀ [汇总节点] 报告生成完毕\n")
    
    end_time = time.time()
    
    print("="*60)
    print(" 最终气象灾害预警报告 ")
    print("="*60)
    print(final_report)
    print("="*60)
    print(f"\n工作流执行总耗时：{end_time - start_time:.2f} 秒")
    print("工作流运行结束。")

if __name__ == "__main__":
    asyncio.run(main())
