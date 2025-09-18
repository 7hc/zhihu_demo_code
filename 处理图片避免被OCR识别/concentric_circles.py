import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np

def draw_concentric_circles(
        spacing=20, 
        num_circles=5, 
        linewidth=5, 
        dpi=100,
        output_file=None):
    """
    绘制一组黑白同心圆，第一个圆是直径为线宽的点
    
    参数：
    spacing: 圆之间的间距（像素）
    num_circles: 圆的数量（包括中心点）
    linewidth: 所有圆的线宽（像素），中心点直径等于此值
    dpi: 每英寸点数（控制像素精度）
    output_file: 输出文件名（如未提供则显示图像）
    """
    # 计算最大圆半径（包括线宽）
    max_radius = (num_circles - 1) * spacing + linewidth/2
    
    # 计算图形尺寸（英寸）
    margin = max_radius * 0.2  # 边距
    total_size = (max_radius * 2 + margin * 2) / dpi
    
    # 创建图形（黑白模式）
    fig, ax = plt.subplots(figsize=(total_size, total_size), dpi=dpi, facecolor='white')
    
    # 移除坐标轴和边距
    ax.set_axis_off()
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    
    # 绘制同心圆（黑色）
    for i in range(num_circles):
        # 第一个圆是直径为线宽的点
        if i == 0:
            radius = linewidth / 2  # 半径 = 直径/2
            fill = True  # 填充中心点
        else:
            radius = i * spacing + linewidth/2
            fill = False  # 其他圆不填充
            
        # 创建圆形对象
        circle = Circle(
            (0.5, 0.5), 
            radius=radius / (fig.get_size_inches()[0] * dpi),  # 转换为相对坐标
            transform=ax.transAxes,
            fill=fill,
            linewidth=linewidth * 72 / dpi if i > 0 else 0,  # 中心点无线宽
            edgecolor='black',
            facecolor='black' if fill else 'none'
        )
        ax.add_patch(circle)
    
    # 设置坐标轴范围
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect('equal')
    
    # 输出或显示结果
    if output_file:
        plt.savefig(output_file, dpi=dpi, facecolor='white', bbox_inches='tight', pad_inches=0)
        print(f"已保存为: {output_file}")
    else:
        plt.show()
    
    # 关闭图形
    plt.close(fig)

draw_concentric_circles(
    spacing=30,
    num_circles=100,
    linewidth=10,
    dpi=120,
    output_file="imageA.png"
)
