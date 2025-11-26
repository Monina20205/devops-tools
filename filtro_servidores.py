lista_servidores = ["app-dev", "app-prod", "db-dev", "db-prod", "test-01"]

for svr in lista_servidores:
    if "prod" in svr:
        print(f"{svr} es critco, cuidado!")
    else:
        print(f"{svr} es de pruebas se puede apagar")