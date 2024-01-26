# CDPTool



> 脚本可能存在些bug，有bug请反馈

## 思路

核心思路是通过开启chrome的debugger，通过脚本连接chrome的cdp，获取断点处浏览器内存中的数据，进行操作

<img src="README.assets/image-20240126153740023.png" alt="image-20240126153740023" style="zoom:50%;" />

## 用法

- 开启Chrome Protocol Monitor

<img src="README.assets/image-20240126153559736.png" alt="image-20240126153559736" style="zoom:50%;" />

<img src="README.assets/image-20240126153637048.png" alt="image-20240126153637048" style="zoom:50%;" />

- 打开chrome cdp ，并设置可以跨域

```
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --remote-debugging-port=2333 "--remote-allow-origins=*"
```

- 找到明文传入位置，下断点，走到断点

<img src="README.assets/image-20240126153856289.png" alt="image-20240126153856289" style="zoom:50%;" />

- 运行脚本，调用js中的函数，获取加解密内容

<img src="README.assets/image-20240126153951261.png" alt="image-20240126153951261" style="zoom:50%;" />