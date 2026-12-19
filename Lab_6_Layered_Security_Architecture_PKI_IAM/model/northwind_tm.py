from pytm import TM, Actor, Server, Datastore, Dataflow, Boundary

tm = TM("Northwind Health - Layered Security Architecture")
tm.description = "Healthcare API with segmented networks, PKI, IAM and WAF"
tm.isOrdered = True

internet = Boundary("Internet - Untrusted")
edge = Boundary("Edge Zone - 172.30.10.0/24")
app = Boundary("Application Zone - 172.30.20.0/24")
data = Boundary("Data Zone - 172.30.30.0/24")
identity = Boundary("Identity and PKI Services")

user = Actor("Healthcare User")
waf = Server("NGINX ModSecurity WAF")
api = Server("Northwind API")
keycloak = Server("Keycloak Identity Provider")
stepca = Server("Smallstep Issuing CA")
db = Datastore("Patient Records Database")

user.inBoundary = internet
waf.inBoundary = edge
api.inBoundary = app
keycloak.inBoundary = identity
stepca.inBoundary = identity
db.inBoundary = data

Dataflow(user, waf, "HTTPS healthcare requests")
Dataflow(waf, api, "Validated API requests")
Dataflow(api, keycloak, "JWT identity validation")
Dataflow(api, db, "Authorized patient data queries")
Dataflow(api, stepca, "Certificate lifecycle requests")

tm.process()
