> 知乎回答 [如何处理图片才能避免图中文字被OCR识别？](https://www.zhihu.com/question/302170944/answer/1952129493297788549) 的Demo.

## 使用

脚本`concentric_circles.py`用于创建同心圆图片, 脚本`image_merge.py`用于合并图片, 脚本`blur_image.py`用于给图片添加高斯模糊.

1. 运行`concentric_circles.py`创建同心圆图片`imageA.png`.
2. 创建一张与`imageA.png`大小相同的图片`imageB.png`, 往里面写入文字.
3. 运行`image_merge.py`合并图片, 生成`imageC.png`.

用法看代码注释.