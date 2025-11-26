infraestructura = {
    "cluster": "k8s-prod-us-east",
    "version": "1.28",
    "nodos": ["worker-01", "worker-02", "master-01"]
}
print (f"Auditando Kluster{infraestructura['cluster']}, v({infraestructura['version']}), Nodo principal:{infraestructura['nodos'][0]}")
print (f"Auditando Kluster{infraestructura['cluster']}, v({infraestructura['version']}), Nodo final:{infraestructura['nodos'][-1]}")