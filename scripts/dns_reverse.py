import dns.resolver 
import dns.reversename

ip = input('Enter IP address: ')

try:
    reverse_name = dns.reversename.from_address(ip) 
    answers = dns.resolver.resolve(reverse_name, 'PTR')
    for host in answers: 
        print('Hostname: ', host)
except Exception as e: 
    print('Error: ', e)