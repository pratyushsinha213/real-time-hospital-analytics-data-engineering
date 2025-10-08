def spark_config(storageAccountName, storageAccountAccessKey):
    # Azure Data Lake Storage (ADLS) configuration
    return spark.conf.set(
        f"fs.azure.account.key.{storageAccountName}.dfs.core.windows.net",
        f"{storageAccountAccessKey}"
    )

