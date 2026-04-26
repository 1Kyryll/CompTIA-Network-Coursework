import dns.resolver 
import time 
import sys 

cache = {}

def dns_lookup(domain, record_type): 
    key = (domain, record_type)
    now = time.time() 

    if key in cache: 
        entry = cache[key]
        if now < entry['entry_at']: 
            remaining = int(entry['expires_at'] - now)
            print(f'[CACHE HIT] {domain} ({record_type})')
            print(f'TTL remaining: {remaining}s')
            for r in entry['records']: 
                print('IP: ', r)
            return 
        else: 
            print('[CACHE EXPIRED]')
            del cache[key]

    print(f'[DNS QUERY] {domain} ({record_type})')
    try: 
        answers = dns.resolver.resolve(domain, record_type)
    except Exception as e :
        print('DNS error: ', e)
        return 
    
    ttl = answers.rrset.ttl
    records = [str(r) for r in answers]
    
    print(f'TTL returned: {ttl}s')
    for r in records: 
        print('IP: ', r)

    if ttl > 0: 
        cache[key] = {
            'records': records, 
            'expires_at': now + ttl
        }
        print('[CACHED]')
    else: 
        print('[NOT CACHED - TTL=0]')

def main(): 
    if len(sys.argv) < 2: 
        print("Usage: python dns_lookup_ttl.py <domain> [record_type]")
        sys.exit(1)
    
    domain = sys.argv[1]
    record_type = sys.argvp[2].upper() if len(sys.argv) < 2 else 'A'

    dns_lookup(domain, record_type)

if __name__ == '__main__':
        main() 