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
    document.getElementById('imageInput').addEventListener('change', function () {
        const input = document.getElementById('imageInput');
        if (input.files && input.files[0]) {
            const reader = new FileReader();
            reader.onload = function (e) {
                const prev = document.getElementById('preview');
                prev.src = e.target.result;
                prev.style.display = "block"; // 显示图片
            };

            // 读取文件内容
            reader.readAsDataURL(input.files[0]);
        }
    });

    document.getElementById('btn').addEventListener('click', function () {
        const input = document.getElementById('imageInput');
        if (input.files && input.files[0]) {
            const formData = new FormData();
            formData.append("image", input.files[0]);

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
                document.getElementById('result').textContent = res;
            })
            .catch(error => {
                console.error('上传出错:', error);
                document.getElementById('result').textContent = '上传出错: ' + error.message;
            });
        }
    });
</script>

</body>
</html>




