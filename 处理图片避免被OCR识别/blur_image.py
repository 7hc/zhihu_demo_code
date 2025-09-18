from PIL import Image, ImageFilter
import argparse

def apply_gaussian_blur(input_path, output_path, radius=5):
    """
    对图片应用高斯模糊并保存结果
    
    参数:
        input_path (str): 输入图片路径
        output_path (str): 输出图片路径
        radius (int): 模糊半径(默认为5)
    """
    try:
        # 打开原始图片
        with Image.open(input_path) as img:
            # 应用高斯模糊
            blurred_img = img.filter(ImageFilter.GaussianBlur(radius=radius))
            # 保存结果
            blurred_img.save(output_path)
            print(f"成功保存模糊图片至: {output_path}")
    
    except Exception as e:
        print(f"处理过程中出错: {str(e)}")

if __name__ == "__main__":
    # 设置命令行参数
    parser = argparse.ArgumentParser(description='为图片添加高斯模糊效果')
    parser.add_argument('input', help='输入图片路径')
    parser.add_argument('output', help='输出图片路径')
    parser.add_argument('--radius', type=float, default=5.0,
                        help='模糊半径(数值越大越模糊，默认为5)')
    
    args = parser.parse_args()
    
    # 应用高斯模糊
    apply_gaussian_blur(args.input, args.output, args.radius)