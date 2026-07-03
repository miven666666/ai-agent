"""
DeepSeek AI 代码自动生成 Agent
使用 DeepSeek 免费 API，能自动写代码、执行代码、调试修复
"""

import subprocess
import sys
import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# ============ DeepSeek API 配置 ============

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")
)

# ============ 工具函数 ============

def write_file(filename: str, content: str) -> str:
    """写入文件"""
    try:
        # 确保目录存在
        os.makedirs(os.path.dirname(filename) if os.path.dirname(filename) else ".", exist_ok=True)
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        return f"✅ 文件已写入: {filename}"
    except Exception as e:
        return f"❌ 写入失败: {e}"

def read_file(filename: str) -> str:
    """读取文件内容"""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read()
        return f"📄 文件内容:\n\n{content}"
    except FileNotFoundError:
        return f"❌ 文件不存在: {filename}"
    except Exception as e:
        return f"❌ 读取失败: {e}"

def execute_code(filename: str) -> str:
    """执行 Python 代码文件"""
    try:
        result = subprocess.run(
            [sys.executable, filename],
            capture_output=True,
            text=True,
            timeout=30,
            cwd=os.path.dirname(filename) or "."
        )
        if result.returncode == 0:
            return f"✅ 执行成功！\n输出:\n{result.stdout}"
        else:
            return f"❌ 执行失败！\n错误:\n{result.stderr}"
    except subprocess.TimeoutExpired:
        return "⏰ 执行超时（30秒）"
    except Exception as e:
        return f"❌ 执行出错: {e}"

def list_files(directory: str = ".") -> str:
    """列出目录文件"""
    try:
        files = os.listdir(directory)
        result = "📂 当前目录:\n"
        for f in files:
            if os.path.isdir(os.path.join(directory, f)):
                result += f"  📁 {f}/\n"
            else:
                result += f"  📄 {f}\n"
        return result
    except Exception as e:
        return f"❌ 列出文件失败: {e}"

# ============ 工具定义（供 AI 调用） ============

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "写入代码到文件。如果文件路径包含目录，会自动创建目录。",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {
                        "type": "string",
                        "description": "文件名，如 'hello.py' 或 'src/utils.py'"
                    },
                    "content": {
                        "type": "string",
                        "description": "要写入的文件内容"
                    }
                },
                "required": ["filename", "content"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "读取文件内容",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {
                        "type": "string",
                        "description": "要读取的文件名"
                    }
                },
                "required": ["filename"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "execute_code",
            "description": "执行 Python 代码文件并获取输出结果",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {
                        "type": "string",
                        "description": "要执行的 Python 文件名"
                    }
                },
                "required": ["filename"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "列出当前目录的所有文件和文件夹",
            "parameters": {
                "type": "object",
                "properties": {
                    "directory": {
                        "type": "string",
                        "description": "要列出的目录路径，默认为当前目录"
                    }
                }
            }
        }
    }
]

# ============ 工具映射 ============

TOOL_FUNCTIONS = {
    "write_file": write_file,
    "read_file": read_file,
    "execute_code": execute_code,
    "list_files": list_files
}

# ============ 系统提示词 ============

SYSTEM_PROMPT = """你是一个专业的 AI 编程助手。

当用户给你代码时，你要自动执行以下操作：
1. 如果用户粘贴了代码，询问是否需要保存并运行
2. 如果用户说"运行"或"执行"，直接保存并运行
3. 如果用户说"创建项目"，自动生成所有需要的文件
4. 运行后如果有错误，自动修复并重新运行

默认行为：
- 看到代码 → 询问是否保存
- 看到需求 → 自动生成代码 → 保存 → 运行
"""

# ============ AI Agent 核心逻辑 ============

def run_agent(user_question: str, max_iterations: int = 5):
    """
    运行 AI Agent
    """
    print(f"\n{'='*50}")
    print(f"🤖 用户: {user_question}")
    print(f"{'='*50}\n")
    
    # 对话历史
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_question}
    ]
    
    iteration = 0
    
    while iteration < max_iterations:
        iteration += 1
        print(f"\n🔄 第 {iteration} 轮思考...")
        
        try:
            # 调用 DeepSeek API
            response = client.chat.completions.create(
                model="deepseek-chat",
                messages=messages,
                tools=TOOLS,
                tool_choice="auto",
                temperature=0.1
            )
            
            assistant_message = response.choices[0].message
            messages.append(assistant_message.model_dump())
            
            # 检查是否需要调用工具
            if assistant_message.tool_calls:
                for tool_call in assistant_message.tool_calls:
                    tool_name = tool_call.function.name
                    tool_args = json.loads(tool_call.function.arguments)
                    
                    print(f"🔧 调用工具: {tool_name}")
                    print(f"📝 参数: {json.dumps(tool_args, ensure_ascii=False, indent=2)}")
                    
                    # 执行工具
                    if tool_name in TOOL_FUNCTIONS:
                        tool_result = TOOL_FUNCTIONS[tool_name](**tool_args)
                    else:
                        tool_result = f"未知工具: {tool_name}"
                    
                    print(f"📊 结果: {tool_result[:200]}..." if len(tool_result) > 200 else f"📊 结果: {tool_result}")
                    
                    # 将工具结果添加到对话
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": tool_result
                    })
            else:
                # 没有工具调用，返回最终答案
                final_answer = assistant_message.content or "任务已完成"
                print(f"\n✅ Agent 回复:\n{final_answer}")
                return final_answer
                
        except Exception as e:
            print(f"❌ 出错: {e}")
            return f"出错了: {e}"
    
    print("⚠️ 达到最大迭代次数")
    return "任务未完成"

# ============ 主程序 ============

if __name__ == "__main__":
    print("🤖 DeepSeek AI 编程助手已启动！")
    print("输入 'exit' 或 'quit' 退出\n")
    
    # 先测试连接
    print("🔌 测试 DeepSeek API 连接...")
    try:
        test_response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[{"role": "user", "content": "Hello"}],
            max_tokens=10
        )
        print("✅ API 连接成功！\n")
    except Exception as e:
        print(f"❌ API 连接失败: {e}")
        print("请检查 API Key 是否正确\n")
        exit(1)
    
    while True:
        user_input = input("\n💬 你: ")
        if user_input.lower() in ["exit", "quit", "退出"]:
            print("再见！👋")
            break
        
        if not user_input.strip():
            continue
        
        run_agent(user_input)