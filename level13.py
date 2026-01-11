import xmlrpc.client
class NoGzipTransport(xmlrpc.client.Transport):
    def send_headers(self, connection, headers):
        headers = [
            (k, v) for (k, v) in headers
            if k.lower() != "accept-encoding"
        ]
        super().send_headers(connection, headers)
proxy = xmlrpc.client.ServerProxy(
    "http://www.pythonchallenge.com/pc/phonebook.php",
    transport=NoGzipTransport()
)
print(proxy.system.listMethods())
# on remarque phone et methodHelp
print(proxy.system.methodHelp('phone'))
# Returns the phone of a person
print(proxy.phone('Bert')) # nom qu'on avait trouvé au problème précédent avec evil4.jpg
# 555-ITALY