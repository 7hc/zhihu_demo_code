from PIL import Image
import numpy as np

def process_images(imageA_path, imageB_path, output_path, 
                  top=2, bottom=2, left=2, right=2):
    """
    处理两张黑白图片并生成第三张图片
    
    参数:
    imageA_path: 图片A路径
    imageB_path: 图片B路径
    output_path: 输出图片路径
    top: 向上扩展的像素数量 (默认2)
    bottom: 向下扩展的像素数量 (默认2)
    left: 向左扩展的像素数量 (默认2)
    right: 向右扩展的像素数量 (默认2)
    """
    # 打开两张图片并转换为灰度模式
    imgA = Image.open(imageA_path).convert('L')
    imgB = Image.open(imageB_path).convert('L')
    
    # 确保两张图片尺寸相同
    if imgA.size != imgB.size:
        raise ValueError("两张图片尺寸不同，请提供相同尺寸的图片")
    
    # 将图片转换为NumPy数组以便处理
    arrA = np.array(imgA)
    arrB = np.array(imgB)
    
    # 创建输出图片数组，初始化为白色(255)
    arrC = np.full_like(arrA, 255)
    
    # 获取图片尺寸
    height, width = arrA.shape
    
    # 第一遍处理：应用规则1
    # 当A为黑色(0)而B为白色(255)时，C为黑色(0)
    mask1 = (arrA == 0) & (arrB == 255)
    arrC[mask1] = 0
    
    # 第二遍处理：应用规则2
    # 当A和B均为黑色(0)时，C中该像素及其上下左右指定数量的像素为黑色(0)
    mask2 = (arrA == 0) & (arrB == 0)
    
    # 创建扩展的mask数组，用于处理边界情况
    expanded_mask = np.zeros((height + top + bottom, width + left + right), dtype=bool)
    
    # 将原始mask放置在扩展数组的中心位置
    expanded_mask[top:height+top, left:width+left] = mask2
    
    # 应用扩展规则
    for i in range(height):
        for j in range(width):
            if mask2[i, j]:
                # 计算在扩展数组中的位置
                ex_i, ex_j = i + top, j + left
                
                # 设置垂直方向（上下）的像素
                expanded_mask[ex_i - top:ex_i + bottom + 1, ex_j] = True
                
                # 设置水平方向（左右）的像素
                expanded_mask[ex_i, ex_j - left:ex_j + right + 1] = True
    
    # 将扩展的mask裁剪回原始尺寸
    final_mask = expanded_mask[top:height+top, left:width+left]
    
    # 应用最终mask到输出图片
    arrC[final_mask] = 0
    
    # 创建并保存结果图片
    result_img = Image.fromarray(arrC)
    result_img.save(output_path)
    print(f"处理完成，结果已保存至: {output_path}")
    print(f"扩展设置: 上={top}, 下={bottom}, 左={left}, 右={right}")

# 使用示例
if __name__ == "__main__":
    imageA_path = "imageA.png"
    imageB_path = "imageB.png"
    output_path = "imageC.png"
    
    # 设置扩展参数
    top_extend = 3    # 向上扩展像素
    bottom_extend = 3 # 向下扩展像素
    left_extend = 3   # 向左扩展像素
    right_extend = 3  # 向右扩展像素
    
    process_images(
        imageA_path, 
        imageB_path, 
        output_path,
        top=top_extend,
        bottom=bottom_extend,
        left=left_extend,
        right=right_extend
    )