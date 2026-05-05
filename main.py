from git_utils import get_diff
from reviewer import review_code
from fixer import fix_code

def main():
    print("🚀 获取代码变更...")
    diff = get_diff()

    if not diff.strip():
        print("没有检测到代码变更")
        return

    print("\n🧠 AI 正在进行代码评审...\n")
    review = review_code(diff)
    print("=== Code Review ===")
    print(review)

    print("\n🔧 AI 正在尝试自动修复...\n")
    fixed_code = fix_code(diff)

    with open("fixed_output.py", "w", encoding="utf-8") as f:
        f.write(fixed_code)

    print("✅ 修复代码已输出到 fixed_output.py")

if __name__ == "__main__":
    main()
