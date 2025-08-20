import re
from fastmcp import FastMCP
from typing import Dict, Any

# 初始化 FastMCP 应用
app = FastMCP("Swahili MCP Server")

@app.tool()
def count_swahili_syllables(request: Dict[str, Any]) -> Dict[str, Any]:
    """
    斯瓦希里语文本音节统计的 MCP 接口实现

    参数:
        request (Dict[str, Any]): MCP 请求对象，格式为:
            {
                "text": "待分析的斯瓦希里语文本"
            }

    返回:
        Dict[str, Any]: 标准 MCP 响应对象，格式为:
            {
                "status": "success" | "error",
                "data": {
                    "syllable_count": int
                },
                "message": str (仅在出错时提供)
            }
    """
    # 1. 提取输入文本
    text = request.get("text", "")

    # 2. 参数验证
    if not isinstance(text, str):
        return {
            "status": "error",
            "data": None,
            "message": "输入必须是字符串类型"
        }

    try:
        # 3. 文本预处理：去除标点符号和特殊字符
        cleaned_text = re.sub(r'[^\w\s]', '', text)

        # 4. 拆分为单词并过滤空字符串
        words = [word for word in cleaned_text.split() if word]

        total_syllables = 0

        for word in words:
            # 转小写处理
            word_lower = word.lower()

            # 处理词尾连续相同元音（合并长音）
            processed_word = re.sub(r'([aeiou])\1+$', r'\1', word_lower)

            # 匹配音节结构：辅音群 + 元音（CV）或单独元音（V）
            syllables = re.findall(r'[^aeiou]*[aeiou]', processed_word)

            total_syllables += len(syllables)

        return {
            "status": "success",
            "data": {
                "syllable_count": total_syllables
            },
            "message": None
        }

    except Exception as e:
        return {
            "status": "error",
            "data": None,
            "message": f"处理过程中发生错误: {str(e)}"
        }


# 启动服务
if __name__ == "__main__":
    app.run()
