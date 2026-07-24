# Blockchain Address Tool

基于 Flask、Web3 和 bitcoinlib 的区块链地址数据处理工具，包含 Web 服务与独立脚本。

## 启动

```bash
python -m venv .venv
pip install -r requirements.txt
python main.py
```

`1.py` 为辅助脚本，`config.py` 保存运行参数。使用前请确认目标网络、RPC 地址和数据库配置。

私钥、助记词和真实资产账户不得写入源码或日志。任何生成、签名或转账相关操作都应先在测试网络和隔离账户验证。
