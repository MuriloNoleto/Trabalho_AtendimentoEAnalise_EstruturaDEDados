_________________________________________________Sistema de Gestão Clínica de Atendimento_________________________________________________

Este projeto consiste em um sistema de gerenciamento de fluxo de atendimento para uma clínica médica, desenvolvido como um aplicativo de console interativo em Python. O objetivo principal é aplicar estruturas de dados lineares, algoritmos de busca e de ordenação para resolver problemas reais de organização, priorização e histórico de dados.



____________________________________________________Estruturas de Dados Utilizadas________________________________________________________

Para atender aos requisitos do projeto, as seguintes estruturas e algoritmos foram implementados manualmente (sem o uso de estruturas prontas do Python como `queue` ou `collections`):

 **Fila Comum (`Queue`):** Gerencia os clientes sem prioridade por ordem de chegada (FIFO).
 **Fila de Prioridade (`PriorityQueue`):** Garante o atendimento preferencial de clientes com prioridade alta, posicionando-os à frente no fluxo de chamadas.
 **Lista Encadeada (`LinkedList`):** Mantém o registro dos clientes que estão em atendimento ativo no momento. Permite remoções eficientes por ID quando o atendimento é concluído.
 **Pilha (`Stack`):** Armazena o histórico recente de atendimentos finalizados para permitir a operação "Desfazer" (LIFO), revertendo a última ação concluída.
 **Busca Binária:** Utilizada para localizar clientes cadastrados de forma otimizada ($O(\log n)$) a partir do ID dentro do array mantido ordenado.
 **Merge Sort:** Algoritmo de ordenação estável utilizado para classificar e exibir o histórico completo de atendimentos com base no tempo de duração.



__________________________________________________Estrutura do Projeto____________________________________________________________________

Os arquivos estão organizados diretamente no diretório raiz para simplificar as importações e execução:

```text
|── main.py          # Menu interativo e loop principal da aplicação
|── manager.py       # Controlador central da lógica de clínica (ClinicalManager)
|── linear.py        # Implementação de Queue, PriorityQueue, Stack e LinkedList
|── sorting.py       # Implementação do algoritmo Merge Sort
|── client.py        # Modelo de dados do Cliente
|── attendant.py     # Modelo de dados do Atendente
>── attendance.py    # Modelo de dados do Registro de Atendimento