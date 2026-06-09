from cryptography.fernet import Fernet
import pandas as pd

def main():

    refresh_data = True

    if ( refresh_data == True ):

        get_data = ''

        with open('input_api.txt', 'rb') as file:

            api_text = file.read()

            api_text = api_text.decode()
            api_text = api_text.replace('\r\n', '\n')

            api_text = api_text.split('\n')

            exchange_key_secret = []

            eks_cell = ['','','']

            for line in api_text:

                print(line)

                if ( line[0] == 'n' ): eks_tumbler = 0
                if ( line[0] == 'k' ): eks_tumbler = 1
                if ( line[0] == 's' ): eks_tumbler = 2

                if (
                        ( line[0] == 'n' )
                        or
                        ( line[0] == 'k' )
                        or
                        ( line[0] == 's' )
                    ):

                    i_symbol = 3

                    while True:

                        try:
                            symbol = line[i_symbol]

                            eks_cell[eks_tumbler] += symbol

                            i_symbol += 1

                        except:
                            break
                
                elif ( line[0] == '>' ):

                    exchange_key_secret.append(eks_cell)

                    eks_cell = ['','','']

        for i in range( len(exchange_key_secret) ):

            get_data += exchange_key_secret[i][0] + '|' + exchange_key_secret[i][1] + '|' + exchange_key_secret[i][2] + '\n'

    print(get_data)

    if ( refresh_data == True ):
        key = Fernet.generate_key()
        with open('key', 'wb') as file: file.write(key)

    with open('key', 'rb') as file: key = file.read()

    cipher_suite = Fernet(key)

    if ( refresh_data == True ):
        cipher_text = cipher_suite.encrypt( get_data.encode() )
        with open('encrypted_file', 'wb') as file: file.write(cipher_text)

    with open('encrypted_file', 'rb') as file: cipher_text = file.read()

    get_data = ( cipher_suite.decrypt(cipher_text) ).decode()

    data_list = get_data.split('\n')

    new_data = []
    for line in data_list:
        new_data.append( line.split('|') )


    df = pd.DataFrame(new_data)
    df.columns = ['exchange', 'key', 'secret']


    print(df)

    api_puck = df

    return api_puck

main()
