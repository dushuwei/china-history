#!/usr/bin/env python3
"""
项目完整性检查脚本
"""
from pathlib import Path

ROOT = Path(__file__).parent

# 期望的文件
EXPECTED_FILES = [
    "app.py",
    "start.sh",
    "requirements.txt",
    "README.md",
    "PROJECT_OVERVIEW.md",
    "data/models.py",
    "data/dynasties/dynasties_data.py",
    "quiz/quiz_data.py"
]

def main():
    print("=" * 60)
    print("中国通史学习系统 - 项目检查")
    print("=" * 60)

    print("\n📁 检查文件...")
    all_ok = True

    for file_path in EXPECTED_FILES:
        full_path = ROOT / file_path
        if full_path.exists():
            print(f"  ✓ {file_path}")
        else:
            print(f"  ✗ {file_path} (缺失)")
            all_ok = False

    print("\n📊 项目统计...")
    py_files = len(list(ROOT.rglob("*.py")))
    md_files = len(list(ROOT.rglob("*.md")))

    print(f"  Python文件: {py_files} 个")
    print(f"  文档文件: {md_files} 个")
    print(f"  总文件数: {len(EXPECTED_FILES)} 个")

    print("\n📚 数据统计...")
    from data.dynasties.dynasties_data import DYNASTIES
    from quiz.quiz_data import QUIZ_QUESTIONS

    print(f"  朝代数据: {len(DYNASTIES)} 个")
    print(f"  测验题目: {len(QUIZ_QUESTIONS)} 道")

    print("\n" + "=" * 60)
    if all_ok:
        print("✅ 项目完整！所有文件已创建。")
        print("\n下一步:")
        print("  1. 运行 ./start.sh 启动应用")
        print("  2. 访问 http://localhost:8502")
        print("  3. 开始学习中国历史！")
    else:
        print("⚠️  项目存在缺失项，请检查上述输出。")
    print("=" * 60)

if __name__ == "__main__":
    main()
