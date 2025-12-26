import streamlit as st
import importlib.util
import os

# -------------------------- 基础配置 --------------------------
# 必须放在所有streamlit操作之前
st.set_page_config(
    page_title="综合数据平台",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"  # 隐藏侧边栏，突出顶部导航
)

# -------------------------- 工具函数 --------------------------
def get_page_files():
    """获取pages文件夹中的Python文件，返回{页面名: 文件名}的字典"""
    pages_dir = "pages"
    # 确保pages文件夹存在
    if not os.path.exists(pages_dir):
        os.makedirs(pages_dir)
        st.warning("pages文件夹不存在，已自动创建，请放入页面文件（如student_profile.py、nanning_food.py）")
    
    # 筛选.py文件，排除__init__.py
    page_files = [f for f in os.listdir(pages_dir) 
                 if f.endswith(".py") and f != "__init__.py"]
    
    # 格式化页面名（去除.py，下划线转空格，首字母大写）
    page_dict = {}
    for file in page_files:
        page_name = os.path.splitext(file)[0].replace("_", " ").title()
        page_dict[page_name] = file
    return page_dict

def load_page(page_file):
    """动态导入并执行指定的页面文件"""
    try:
        file_path = os.path.join("pages", page_file)
        # 动态导入模块
        spec = importlib.util.spec_from_file_location("dynamic_page", file_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    except Exception as e:
        st.error(f"页面加载失败：{str(e)}")
        st.info("请检查pages文件夹中的文件是否存在语法错误，或文件名是否正确")

# -------------------------- 顶部导航栏 --------------------------
# 定义需要优先显示的页面（如果存在）
target_pages = ["数字档案", "美食数据仪表盘", "个人简历"]
page_dict = get_page_files()

# 整理导航选项：优先显示目标页面，再显示其他页面
nav_options = []
for target in target_pages:
    if target in page_dict.keys():
        nav_options.append(target)
# 添加其他页面（去重）
for page in page_dict.keys():
    if page not in nav_options:
        nav_options.append(page)

# 如果没有导航选项，显示默认提示
if not nav_options:
    nav_options = ["请在pages文件夹添加页面文件"]

# 创建顶部导航栏（使用selectbox模拟，更贴合顶部导航的视觉效果）
col1, col2, col3 = st.columns([0.1, 0.8, 0.1])
with col2:  # 居中显示导航栏
    selected_page = st.selectbox(
        "导航菜单",
        options=nav_options,
        index=0,
        label_visibility="collapsed",  # 隐藏默认标签
        key="top_nav",
        # 自定义样式：让选择框更像导航栏
        format_func=lambda x: f"📌 {x}" if x in target_pages else f"📄 {x}"
    )

# 分割线，区分导航栏和主内容区
st.divider()

# -------------------------- 主内容区 --------------------------
if selected_page == "请在pages文件夹添加页面文件":
    st.empty()  # 空内容
else:
    # 加载选中的页面
    st.header(selected_page)
    load_page(page_dict[selected_page])

# -------------------------- 自定义样式 --------------------------
# 隐藏默认的Streamlit样式，美化顶部导航
hide_default_style = """
<style>
    /* 隐藏侧边栏和默认菜单 */
    [data-testid="stSidebar"] {display: none !important;}
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* 美化顶部选择框（导航栏） */
    [data-testid="stSelectbox"] {
        width: 100% !important;
        padding: 0 !important;
    }
    [data-testid="stSelectbox"] > div > div {
        border: 1px solid #262730;
        border-radius: 8px;
        background-color: #1e1e2f;
        color: white;
    }
    
    /* 整体背景色适配深色模式 */
    .stApp {
        background-color: #0e0e12;
        color: white;
    }
</style>
"""
st.markdown(hide_default_style, unsafe_allow_html=True)