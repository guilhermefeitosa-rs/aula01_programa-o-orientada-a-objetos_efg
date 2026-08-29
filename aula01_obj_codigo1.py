#==================================================================
# ESCOLA DO FUTURO DE GOIÁS (EFG) - SISTEMA INTEGRADO
# Desenvolvedores: Alunos do Curso Técnico em Dev Web e Mobile II
# Aula: Introdução a Classes e Objetos em Python
#==================================================================

class Aluno:

    # 2. O MÉTODO CONSTRUTOR (__init__)
    def __init__(self, nome_completo, matricula, curso_atual):

        self.nome = nome_completo
        self.registro = matricula
        self.curso = curso_atual
        self.presencas = 0

    def registrar_presencas(self):
        self.presencas += 1
        print(f"✔️  Presença confirmada para {self.nome}")

    def exibir_perfil(self):
        print("\n" + "=" * 30)
        print(f"DADOS DO ESTUDANTE | EFG")
        print("=" * 30)
        print(f"Nome: {self.nome}")
        print(f"Matrícula: {self.registro}")
        print(f"Presenças: {self.presencas}")
        print("=" * 30 + "\n")


if __name__ == "__main__":
    print("Iniciando o Sistema integrado EFG")

    aluno_a = Aluno("Guilherme Feitosa", "EFG-2026-01", "Dev Web II")
    aluno_b = Aluno("Luiz Souza", "EFG-2026-02", "Dev Web II")

    print(">>> Realizando chamada...")

    aluno_a.registrar_presencas()
    aluno_a.registrar_presencas()
    aluno_a.registrar_presencas()
    aluno_a.registrar_presencas()
    aluno_a.registrar_presencas()
    aluno_a.registrar_presencas()

    aluno_b.registrar_presencas()

    aluno_a.exibir_perfil()
    aluno_b.exibir_perfil()
