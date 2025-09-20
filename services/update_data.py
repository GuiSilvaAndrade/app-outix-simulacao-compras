def update_data(num):
    '''
    Update 1.200,00 to 1200
    '''

    num_int = ''

    for i in range(len(num)):

        # Update string with numbers only
        if num[i] != '.' and num[i] != ',':
            num_int += num[i]

        # When find the comma (,), convert it to an integer
        if num[i] == ",":
            num_int = int(num_int)  
            return num_int