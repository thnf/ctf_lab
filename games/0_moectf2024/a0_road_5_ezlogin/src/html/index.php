<html>

<head>
    <meta charset="UTF-8">
    <title>Login</title>
</head>

<body>

<a href="readme.php">readme</a>
<br/>

<form id="form" >
    <label for="lb-username">用户名</label>
    <input id="lb-username" type="text" name="username">
    <br/>
    <label for="lb-password">密码</label>
    <input id="lb-password" type="password" name="password">

    <br/>
    <input type="button" value="登录" onclick="login()">
</form>

<span id="span_result"></span>

<script>
    function login() {
        const form = document.getElementById('form');
        const formData = new FormData(form);

        // 使用 fetch API 发送 POST 请求
        fetch('login.php', {
            method: 'POST',
            body: formData
        })
        .then(response => {
            if (!response.ok) {
                throw new Error('网络响应异常');
            }
            return response.text();
        })
        .then(result => {
            console.log(result);
            document.getElementById('span_result').textContent = result;
        })
        .catch(error => {
            console.error('请求出错:', error);
            document.getElementById('span_result').textContent = '请求出错: ' + error.message;
        });
    }
</script>
</body>

</html>