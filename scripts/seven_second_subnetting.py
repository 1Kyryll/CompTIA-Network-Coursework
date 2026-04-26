print('This is a "Seven second method" subnet calculations app')

ip_address = input('Write an IP address: ')
cidr = int(input('Write down a CIDR of this IP address: /'))

ip_address_octets = [int(x) for x in ip_address.split(".")]

def get_subnet_mask(cidr): 
    mask = (0xffffffff << (32 - cidr)) & 0xffffffff
    return [(mask >> (8 * i)) & 0xff for i in reversed(range(4))]

def get_network_id(ip, mask):
    output = []
    for x in range(4): 
        value = ip[x] & mask[x]
        output.append(value)
    
    return output 

def get_broadcast_address(ip, mask):
    output = []
    for x in range(4): 
        value = ip[x] | (255 - mask[x])
        output.append(value)
        print(value)
    
    return output       

mask =  get_subnet_mask(cidr)
get_broadcast_address(ip_address_octets, mask)
