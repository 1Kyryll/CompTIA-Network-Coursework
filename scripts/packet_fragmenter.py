def fragment_packet(data, mtu): 
    #max data size = MTU - IP header size 
    header_size = 20 
    payload_size = mtu - header_size 

    fragments = []
    for i in range(0, len(data), payload_size): 
        fragments.append(data[i:i+payload_size])

    return fragments

packet = b'A' * 4000
output = fragment_packet(packet, 1500)

fragment_info = {
    f'Fragment {i + 1}': len(fragment)
    for i, fragment in enumerate(output)
}

print(f'Original size: {len(packet)}')
for k, v in fragment_info.items(): 
    print(f'{k}: {v} bytes')
