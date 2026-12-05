FROM python:3.12-slim
WORKDIR /app
COPY data.py engine.py wallets.py six_core.py council.py sandbox_api.py honeypotx.py flow.py analytics.py features.py monad.py main.py ./
CMD ["python", "main.py", "demo"]
