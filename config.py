import hashlib
import re

from dataclasses import dataclass


@dataclass
class Config:
    proxy_host: str
    proxy_port: int
    plant: str
    env: str
    login: int
    _password: str

    @classmethod
    def static(cls) -> 'Config':
        """
        Create a config instance with static parameters.

        Not safe to use in production, consider loading the settings from environment variables
        """
        config_class = cls(
            # 'demo-managerapi.p.ctrader.com' or 'live-managerapi.p.ctrader.com' for production deployment in UK
            # 'demo-managerapi-us.p.ctrader.com' or 'live-managerapi-us.p.ctrader.com' for production deployment in US
            # 'uat-demo.p.ctrader.com' or 'uat-demo.p.ctrader.com' for UAT
            proxy_host='demo-managerapi.p.ctrader.com',
            proxy_port=5011,
            # 'plantId' from the integration file
            plant='example',
            # 'demo' or 'live'
            env='demo',
            # Manager login created in cBroker
            login=12345,
            # The above manager's password
            _password='12345'
        )
        return config_class

    @property
    def password_hash(self) -> str:
        """
        Return md5 hash of self.__password.

        If it is already a hash, return it as is
        """
        if re.match(r"([a-fA-F\d]{32})", self._password):
            return self._password
        return hashlib.md5(self._password.encode()).hexdigest()
