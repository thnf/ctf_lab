<html>
<head>
    <meta charset="UTF-8">
    <title>MoeCTF? 启动！</title>
</head>
<body>

<a href="readme.php">readme.txt</a>
<p>在开始 MoeCTF 的旅程之前，我们先来体验一下黑入一台电脑的感觉</p>
<p>RCE, 又名远程命令执行漏洞，当你获得了目标机器的命令执行权限之后，你就可以获得你想要的 flag</p>
<p>现在，你已经 getshell 了，在这里获得你的 flag 吧</p>
<p>下面是一个命令执行框，在这里你可以执行任何你想要执行的系统命令:</p>

<!--禁止回车提交表单-->
<form id="form" onsubmit="return false">
    <label for="command">在此输入命令: </label>
    <input id="command" type="text" name="command">
    <input id="submit" type="button" value="执行" onclick="exec()">
</form>

<br/>
<div id="result">
    <p>执行结果：</p>
    <span id="span_result"></span>
</div>

<script>
    function exec() {
        const form = document.getElementById('form');
        const formData = new FormData(form);
        const urlEncodedData = new URLSearchParams(formData).toString();

        fetch('cmd.php', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded'
            },
            body: urlEncodedData
        })
       .then(response => {
            if (!response.ok) {
                throw new Error(response.statusText);
            }
            return response.text();
        })
       .then(result => {
            console.log(result);
            document.getElementById('span_result').innerHTML = result;
        })
       .catch(error => {
            console.log(error);
            document.getElementById('span_result').innerHTML = error.message;
        });
    }
</script>


</body>
</html>




