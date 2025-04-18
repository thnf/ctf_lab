<html>
<head>
    <meta charset="UTF-8">
    <title>文件上传</title>
</head>
<body>

<a href="readme.php">readme</a>
<form action="index.php" method="post">

    <input type="file" id="imageInput" name="image" >

    <img id="preview" src="#" alt="图片预览" style="display: none; width: 300px; height: auto">

    <input id="btn" type="button" value="上传图片">

</form>

<br/>

<span id="result"></span>

<script>
    // 获取元素
    const imageInput = document.getElementById('imageInput');
    const preview = document.getElementById('preview');
    const btn = document.getElementById('btn');
    const result = document.getElementById('result');

    // 监听文件选择变化
    imageInput.addEventListener('change', function () {
        console.log("onchange");
        if (this.files && this.files[0]) {
            const reader = new FileReader();
            reader.onload = function (e) {
                preview.src = e.target.result;
                preview.style.display = "block"; // 显示图片
            };

            // 读取文件内容
            reader.readAsDataURL(this.files[0]);
        }
    });

    // 定义获取文件扩展名的函数
    function getFileExtension(filename) {
        // 假设filename是一个包含文件名的字符串
        // 使用split('.')分割字符串，得到一个数组
        // 然后使用pop()获取数组的最后一个元素，即后缀名
        return filename.split('.').pop().toLowerCase(); // 转换为小写以统一比较
    }

    // 监听上传按钮点击事件
    btn.addEventListener('click', function () {
        if (imageInput.files && imageInput.files[0]) {
            const file = imageInput.files[0];
            const extension = getFileExtension(file.name);
            console.log(extension);
            if (extension !== "jpg" && extension !== "png" && extension !== "gif") {
                result.textContent = "只能上传 jpg/png/gif 格式的图片哦";
                return;
            }

            const formData = new FormData();
            formData.append("image", file);

            // 使用 fetch API 发送 POST 请求
            fetch('upload.php', {
                method: 'POST',
                body: formData
            })
            .then(response => {
                if (!response.ok) {
                    throw new Error('网络响应失败');
                }
                return response.text();
            })
            .then(res => {
                console.log(res);
                result.textContent = res;
            })
            .catch(error => {
                console.error('上传出错:', error);
                result.textContent = '上传出错: ' + error.message;
            });
        }
    });
</script>

</body>
</html>




