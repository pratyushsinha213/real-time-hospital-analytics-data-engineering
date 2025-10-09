
class AzureDatabricksToStorageLakeConfig:
    def __init__(self):
        pass
    def spark_config(self, storageAccountName, storageAccountAccessKey):
        # Azure Data Lake Storage (ADLS) configuration
        return spark.conf.set(
            f"fs.azure.account.key.{self.storageAccountName}.dfs.core.windows.net",
            f"{self.storageAccountAccessKey}"
        )