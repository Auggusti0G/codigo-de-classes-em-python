from typing import List, Dict, Optional

class Disciplina:
    """Representa uma matéria com suas respectivas notas."""
    def __init__(self, nome: str) -> None:
        self.nome: str = nome
        self.__notas: List[float] = []  # Atributo privado

    def adicionar_nota(self, nota: float) -> None:
        if 0.0 <= nota <= 10.0:
            self.__notas.append(nota)
        else:
            raise ValueError("A nota deve ser entre 0.0 e 10.0")

    def calcular_media(self) -> float:
        if not self.__notas:
            return 0.0
        return sum(self.__notas) / len(self.__notas)

    @property
    def notas(self) -> List[float]:
        return self.__notas


class Aluno:
    """Representa o estudante e seu histórico de disciplinas."""
    def __init__(self, nome: str, ra: str) -> None:
        self.nome: str = nome
        self.ra: str = ra
        self.historico: Dict[str, Disciplina] = {}

    def matricular_em_disciplina(self, nome_disciplina: str) -> None:
        if nome_disciplina not in self.historico:
            self.historico[nome_disciplina] = Disciplina(nome_disciplina)

    def lancar_nota(self, nome_disciplina: str, nota: float) -> None:
        if nome_disciplina in self.historico:
            self.historico[nome_disciplina].add_permission = self.historico[nome_disciplina].adicionar_nota(nota)
        else:
            print(f"[ERRO] Aluno não matriculado em {nome_disciplina}")

    def obter_gpa_geral(self) -> float:
        """Calcula a média geral de todas as disciplinas do aluno."""
        if not self.historico:
            return 0.0
        medias = [disc.calcular_media() for disc in self.historico.values()]
        return sum(medias) / len(medias)


class Turma:
    """
    Gerencia um grupo de alunos.
    Contém os métodos concretos de processamento de listas e loops.
    """
    def __init__(self, codigo_turma: str) -> None:
        self.codigo_turma: str = codigo_turma
        self.lista_alunos: List[Aluno] = [] # Lista solicitada

    def adicionar_aluno(self, aluno: Aluno) -> None:
        self.lista_alunos.append(aluno)

    def gerar_relatorio_desempenho(self, nome_disciplina: str) -> Dict[str, List[str]]:
        """
        MÉTODO CONCRETO SOLICITADO:
        Varre a lista de alunos utilizando loops 'for' para filtrar 
        quem foi aprovado ou ficou de recuperação em uma matéria específica.
        """
        aprovados: List[str] = []
        recuperacao: List[str] = []

        # Loop 'for' percorrendo a lista de objetos Aluno
        for aluno in self.lista_alunos:
            if nome_disciplina in aluno.historico:
                media = aluno.historico[nome_disciplina].calcular_media()
                
                # Regra de negócio acadêmica
                if media >= 7.0:
                    aprovados.append(f"{aluno.nome} (RA: {aluno.ra}) - Média: {media:.1f}")
                else:
                    recuperacao.append(f"{aluno.nome} (RA: {aluno.ra}) - Média: {media:.1f}")
            else:
                recuperacao.append(f"{aluno.nome} (RA: {aluno.ra}) - Sem notas lançadas")

        return {
            "Aprovados": aprovados,
            "Recuperação": recuperacao
        }


# --- EXECUÇÃO DO SISTEMA ---
if __name__ == "__main__":
    # 1. Criando a Turma
    turma_python = Turma(codigo_turma="PY-2026")

    # 2. Criando os Alunos (Baseado no padrão que você já usou antes)
    rafael = Aluno("Rafael Augusto", "332232")
    joao = Aluno("João Silva", "445566")

    # 3. Matriculando e inserindo notas
    for estudante in [rafael, joao]:
        turma_python.adicionar_aluno(estudante)
        estudante.matricular_em_disciplina("Programação")

    # Notas do Rafael
    rafael.lancar_nota("Programação", 8.5)
    rafael.lancar_nota("Programação", 9.0)

    # Notas do João
    joao.lancar_nota("Programação", 5.0)
    joao.lancar_nota("Programação", 6.5)

    # 4. Gerando o relatório usando o método com loop e lista
    relatorio = turma_python.gerar_relatorio_desempenho("Programação")

    # Exibindo os resultados formatados
    print(f"=== RELATÓRIO DA TURMA {turma_python.codigo_turma} ===")
    print("\n🟢 Alunos Aprovados:")
    for registro in relatorio["Aprovados"]:
        print(f"  • {registro}")

    print("\n🔴 Alunos em Recuperação:")
    for registro in relatorio["Recuperação"]:
        print(f"  • {registro}")