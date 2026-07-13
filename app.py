# -*- coding: utf-8 -*-
"""
Created on Mon Jul 13 14:00:26 2026

@author: JXN4WX
"""

import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

# ========== 页面配置 ==========
st.set_page_config(
    page_title="待办事项",
    page_icon="✅",
    layout="centered"
)

# ========== 初始化数据 ==========
if 'todos' not in st.session_state:
    st.session_state.todos = [
        {"任务": "学习 Streamlit", "截止日期": datetime.now().date(), "状态": "进行中", "优先级": "高"},
        {"任务": "写项目文档", "截止日期": datetime.now().date() + timedelta(days=3), "状态": "未开始", "优先级": "中"},
    ]

# ========== 标题 ==========
st.title("✅ 我的待办事项")
st.caption("一个简单的任务管理器")

# ========== 侧边栏：添加新任务 ==========
with st.sidebar:
    st.header("➕ 添加新任务")
    with st.form("add_todo", clear_on_submit=True):
        new_task = st.text_input("任务名称", placeholder="输入要做的事...")
        col1, col2 = st.columns(2)
        with col1:
            deadline = st.date_input("截止日期", datetime.now().date())
        with col2:
            priority = st.selectbox("优先级", ["低", "中", "高"])
        submitted = st.form_submit_button("添加任务")
        
        if submitted and new_task:
            st.session_state.todos.append({
                "任务": new_task,
                "截止日期": deadline,
                "状态": "未开始",
                "优先级": priority
            })
            st.success(f"已添加：{new_task}")
            st.rerun()

# ========== 主体：任务列表 ==========
if not st.session_state.todos:
    st.info("还没有任务，在侧边栏添加一个吧！")
else:
    df = pd.DataFrame(st.session_state.todos)
    
    # 统计卡片
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("总任务", len(df))
    with col2:
        st.metric("进行中", len(df[df['状态'] == '进行中']))
    with col3:
        st.metric("已完成", len(df[df['状态'] == '已完成']))
    
    st.divider()
    
    # 显示任务列表
    for i, todo in enumerate(st.session_state.todos):
        with st.container():
            cols = st.columns([6, 2, 2, 2])
            
            # 优先级颜色
            priority_color = {"高": "🔴", "中": "🟡", "低": "🟢"}
            
            with cols[0]:
                if todo['状态'] == '已完成':
                    st.markdown(f"~~{todo['任务']}~~ {priority_color[todo['优先级']]}")
                else:
                    st.markdown(f"**{todo['任务']}** {priority_color[todo['优先级']]}")
                st.caption(f"📅 {todo['截止日期']}")
            
            with cols[1]:
                st.caption(todo['状态'])
            
            with cols[2]:
                if todo['状态'] != '已完成':
                    if st.button("✅ 完成", key=f"done_{i}"):
                        st.session_state.todos[i]['状态'] = '已完成'
                        st.rerun()
            
            with cols[3]:
                if st.button("🗑️ 删除", key=f"del_{i}"):
                    st.session_state.todos.pop(i)
                    st.rerun()
            
            st.divider()

# ========== 底部 ==========
st.caption("数据仅保存在当前会话中，刷新页面会重置。")