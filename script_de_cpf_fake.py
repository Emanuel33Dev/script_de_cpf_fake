import random
import argparse



class GeradorCPF:
    def __init__(self):
        self.numeros = []
        self.cpf_gerador = ""

    def calcular_digito(self, base, multiplicadores):
        """Calcula um digito verificador do CPF"""
        soma = sum(int(digito) * mult for digito, mult in zip(base, multiplicadores))
        resto = soma % 11
        return 0 if resto < 2 else 11 - resto

    def gerar_cpf(self, com_mascara=True, estado=None):
        """Gerar 9 primeiro dígito"""
        if estado:
            primeiros = [random.randint(0, 9) for _ in range(8)]
            primeiros.append(estado)
        else:
            primeiros = [random.randint(0, 9) for _ in range(9)]

        """Calcular primeiro dígito verificador"""
        primeir_digito = self.calcular_digito(primeiros, range(10,1,-1))

        """Calcular segundo dígito verificador"""
        base_segundo = primeiros + [primeir_digito]
        segundo_digito = self.calcular_digito(base_segundo, range(11,1,-1))

        """Montar CPF"""

        cpf_numeros = primeiros + [primeir_digito, segundo_digito]
        self.numeros = cpf_numeros

        if com_mascara:
            cpf = f"{''.join(map(str, cpf_numeros[:3]))}.{''.join(map(str, cpf_numeros[3:6]))}.{''.join(map(str, cpf_numeros[6:9]))}-{''.join(map(str, cpf_numeros[9:]))}"
        else:
            cpf = ''.join(map(str, cpf_numeros))

            self.cpf_gerador = cpf
        return cpf

    def validar_cpf(self, cpf):
        """Valida se um CPF é matematicamente correto"""
        cpf_limpo = ''.join(filter(str.isdigit, str(cpf)))

        if len(cpf_limpo) != 11:
            return False
        """Verificar se todos os dígito são iguais (CPF inválido)"""
        if len(set(cpf_limpo)) == 1:
            return False

        """Separar dígitos"""
        primeiros = list(map(int, cpf_limpo[:9]))
        digitos_informados = list(map(int, cpf_limpo[9:]))

        """Calcular dígito verificadores"""
        primeiro_digito = self.calcular_digito(primeiros, range(10, 1, -1))
        base_segundo = primeiros + [primeiro_digito]
        segundo_digito = self.calcular_digito(base_segundo, range(11,1,-1))

        return digitos_informados == [primeiro_digito, segundo_digito]

    def gerar_lote(self, quantidade=10, com_mascara=True):
        """Gera múltiplos CPFs"""
        cpfs = []
        for _ in range(quantidade):
            cpfs.append(self.gerar_cpf(com_mascara))
        return cpfs

    def cpf_para_estado(self, cpf):
        """Identifica o estado de origem do CPF (último dígito antes dos verificadores"""
        cpf_limpo = ''.join(filter(str.isdigit, str(cpf)))
        if len(cpf_limpo) < 9:
            return None

        digito_estado = int(cpf_limpo[8])
        estados ={
            1: "Distrito Federal, Goiás, Mato Grosso, Mato Grosso do Sul, Tocantins",
            2: "Pará, Amazonas, Acre, Amapá, Rondônia, Roraima",
            3: "Ceará, Maranhão, Piauí",
            4: "Pernambuco, Rio Grande do Norte, Paraíba, Alagoas",
            5: "Bahia, Sergipe",
            6: "Minas Gerais",
            7: "Rio de Janeiro, Espírito Santo",
            8: "São Paulo",
            9: "Paraná, Santa Catarina",
            0: "Rio Grande do Sul"
        }
        return estados.get(digito_estado, "Estado não identificado")

    def formatar_cpf(self, cpf):
        """Formata um CPF sem máscara"""
        cpf_limpo = ''.join(filter(str.isdigit, str(cpf)))
        if len(cpf_limpo) == 11:
            return f"{cpf_limpo[:3]}.{cpf_limpo[3:6]}.{cpf_limpo[6:9]}-{cpf_limpo[9:]}"
        return cpf


    def salvar_em_arquivo(self, cpfs, nome_arquivo="cpfs.txt"):
        """Sem função de salvar por enquanto kkkkkk"""
        pass

def main():
    parser = argparse.ArgumentParser(
        description="Gerador de CPF para teste",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument('-g', '--gerar', type=int, metavar='N',
                    help='Gerar N CPFs (padrão: 1)')
    parser.add_argument('-s', '--sem-mascara', action='store_true',
                        help='Gerar CPFs sem máscara (apenas números)')
    parser.add_argument('-e', '--estado', type=int, choices=range(0, 10),
                        help='Fixar estado (0-9) no CPF')
    parser.add_argument('-v', '--validar', metavar='CPF',
                        help='Validar um CPF específico')
    parser.add_argument('-f', '--formatar', metavar='CPF',
                        help='Formatar um CPF sem máscara')
    parser.add_argument('--estado-info', metavar='CPF',
                        help='Identificar estado de um CPF')
    parser.add_argument('-o', '--output', metavar='ARQUIVO',
                        help='Salvar CPFs gerados em arquivo')
    parser.add_argument('-c', '--colorido', action='store_true',
                        help='Mostrar CPFs com cores')

    args = parser.parse_args()

    gerador = GeradorCPF()


    cores = {
        'verde': '\033[92m',
        'azul': '\033[94m',
        'amarelo': '\033[93m',
        'roxo': '\033[95m',
        'ciano': '\033[96m',
        'reset': '\033[0m',
        'negrito': '\033[1m'
    }


    """Validar CPF"""
    if args.validar:
        valido = gerador.validar_cpf(args.validar)
        if valido:
            print(f"{cores['verde']}✅ CPF{args.validar} é VÁLID0! {cores['reset']}")
        else:
            print(f"{cores['vermelho'] if 'vermelho' in cores else ''}❌ CPF {args.validar} é INVÁLIDO! {cores['reset']}")
            return
    if args.estado_info:
        estado = gerador.cpf_para_estado(args.estado_info)
        print(f"Estado de origem: {cores['amarelo']}{estado}{cores['reset']}")
        return

    """Gerar CPFs"""
    quantidades = args.gerar if args.gerar else 1
    mascara = not args.sem_mascara

    if args.estado is not None:
        print(f"{cores['ciano']}📍 fixado estado: {args.estado}{cores['reset']}")

    if quantidades == 1:
        cpf = gerador.gerar_cpf(mascara, args.estado)
        if args.colorido:
            print(f"\n{cores['negrito']}{cores['verde']} CPF GERADO:{cores['reset']}")
            print(f"\n{cores['azul']} {cpf}{cores['reset']}\n")
        else:
            print(f"\nCPF GERADO: {cpf}\n")
    else:
        cpfs = gerador.gerar_lote(quantidades, mascara)

        print(f"\n{cores['negrito']}{cores['verde']} {quantidades} CPFs GERADOS:{cores['reset']}\n")

        for i, cpf in enumerate(cpfs, 1):
            if args.colorido:
                cor = random.choice([cores['azul'], cores['amarelo'], cores['roxo'], cores['ciano']])
                print(f"{i:4d}. {cor}{cpf}{cores['reset']}")
            else:
                print(f"{i:4d}.{cpf}")

        print()

        """Salvar em arquivo se especifico"""

        if args.output:
            gerador.salvar_em_arquivo(cpfs, args.output)

        else:
            respota = str(input(f"{cores['amarelo']} Salvar CPFs em arquivo? (S/N): {cores['reset']}"))
            if respota.lower() == 'S':
                gerador.salvar_em_arquivo(cpfs)

if __name__ == "__main__":
    print("""                                                       

    ▄█████ █████▄ ██████ ▄▄▄▄   ██████ ▄▄▄  ▄▄ ▄▄ ▄▄▄▄▄  ▄▄▄▄ 
    ██     ██▄▄█▀ ██▄▄  ███▄▄   ██▄▄  ██▀██ ██▄█▀ ██▄▄  ███▄▄ 
    ▀█████ ██     ██    ▄▄██▀   ██    ██▀██ ██ ██ ██▄▄▄ ▄▄██▀ 
                                                              """)

    main()