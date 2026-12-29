"""
level-agent
游戏关卡智能生成与校验 Agent
基于大模型，接收关卡需求，生成关卡并做简单可行性检查
"""

def generate_level(requirement: str):
    """根据需求生成关卡布局"""
    print(f"收到关卡需求：{requirement}")
    # 这里实际项目中替换成调用 DeepSeek API
    level_map = [
        ["S", ".", ".", "#", "."],
        ["#", "#", ".", "#", "."],
        [".", ".", ".", ".", "E"]
    ]
    return level_map


def check_level_valid(level_map):
    """简单校验：起点 S、终点 E 是否存在"""
    has_start = any("S" in row for row in level_map)
    has_end = any("E" in row for row in level_map)
    if has_start and has_end:
        return True, "关卡校验通过，包含起点和终点"
    return False, "关卡异常，缺少起点或终点"


if __name__ == "__main__":
    req = "生成一个简单平台跳跃关卡，起点在左上角，终点在右下角"
    level = generate_level(req)
    ok, msg = check_level_valid(level)
    print("关卡布局：")
    for line in level:
        print(line)
    print("校验结果：", msg)
