# Definindo o plano de ação com tarefas, responsáveis, datas e recursos
plano_acao = [
    {
        "tarefa": "Levantamento de requisitos",
        "responsavel": "Analista de sistemas",
        "data_inicio": "01/10/2025",
        "data_fim": "05/10/2025",
        "recursos": ["Entrevistas", "Questionários", "Computador"]
    },
    {
        "tarefa": "Desenvolvimento do protótipo",
        "responsavel": "Equipe de desenvolvedores",
        "data_inicio": "06/10/2025",
        "data_fim": "15/10/2025",
        "recursos": ["IDE", "Servidor em nuvem", "Banco de dados"]
    },
    {
        "tarefa": "Testes e validação",
        "responsavel": "Testador/usuários finais",
        "data_inicio": "16/10/2025",
        "data_fim": "20/10/2025",
        "recursos": ["Ambiente de testes", "Relatórios de erros"]
    },
    {
        "tarefa": "Implantação e treinamento",
        "responsavel": "Administrador do sistema",
        "data_inicio": "21/10/2025",
        "data_fim": "25/10/2025",
        "recursos": ["Manual do usuário", "Computador", "Projetor"]
    }
]

# Exibindo o plano de ação
for tarefa in plano_acao:
    print(f"Tarefa: {tarefa['tarefa']}")
    print(f"Responsável: {tarefa['responsavel']}")
    print(f"Data de início: {tarefa['data_inicio']}")
    print(f"Data de fim: {tarefa['data_fim']}")
    print(f"Recursos: {', '.join(tarefa['recursos'])}")
    print("-" * 40)
