# TRON Address Generator

批量生成 TRON 私钥与地址、查询 TRX/USDT 余额并把结果写入本地数据库的 Python 工具。

## 启动

```bash
python -m venv .venv
pip install -r requirements.txt
python main.py
```

`1.py` 为辅助脚本，`config.py` 保存运行参数。使用前请确认目标网络、RPC 地址和数据库配置。

私钥、助记词和真实资产账户不得写入源码或日志。任何生成、签名或转账相关操作都应先在测试网络和隔离账户验证。

## 工作原理

生成线程创建随机私钥，经椭圆曲线公钥和 Keccak 哈希推导 TRON 地址，再用 Base58Check 编码；地址先查重，然后与私钥一起写入 SQLite。程序通过配置的 TRON RPC 查询原生 TRX 和 TRC20 USDT 余额，并把运行状态、异常或命中结果发送到 Telegram。`1.py` 还包含新区块交易扫描和交易记录逻辑，`main.py` 侧重持续生成与日志轮换。由于数据库保存可控制资产的私钥，必须加密、限制权限并禁止用于未授权资金操作。
