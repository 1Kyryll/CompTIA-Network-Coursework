import sys 
import dns.resolver 
import dns.reversename 

if len(sys.argv) < 3: 
    print('Usage: python dns_tool.py <domain|ip> <record_type>')
    sys.exit(1)

target = sys.argv[1]
record_type =sys.argv[2].upper()

try:
    if record_type == 'PTR': 
        rev = dns.reversename.from_address(target)
        result = dns.resolver.resolve(rev, 'PTR')
    else: 
        result = dns.resolver.resolve(target, record_type)

    for r in result: 
        print(r)
        print(result.rrset.ttl)

except Exception as e: 
    print('Error: ', e)