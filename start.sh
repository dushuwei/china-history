#!/bin/bash

# 中国通史学习系统 - 启动脚本

echo "========================================"
echo "中国通史学习系统"
echo "========================================"

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
echo "激活虚拟环境..."
source venv/bin/activate

# 安装依赖
echo "安装依赖包..."
pip install -q -r requirements.txt

echo ""
echo "启动应用..."
echo "浏览器将自动打开，或访问 http://localhost:8502"
echo ""
echo "按 Ctrl+C 停止服务"
echo ""

# 启动应用（使用8502端口，避免与量化系统冲突）
streamlit run app.py --server.port 8502 --server.address 0.0.0.0
