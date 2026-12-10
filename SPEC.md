## 1. Problema
Decidir se um pedido de empréstimo deve ser aprovado ou não,
estimando o risco de inadimplência.

## 2. Usuário
O analista de crédito, que usa o risco para decidir.

## 3. Entrada e saída
Entrada (conhecida no pedido): renda, valor pedido,
dívidas atuais, atrasos em empréstimos anteriores.
Saída: probabilidade de não pagar (0 a 100%) e a recomendação.

## 4. Sucesso
Recall importa porque mostra quantos inadimplentes foram bloqueados.
Precision importa porque mostra a precisão de bloqueio, se realmente a pessoa que foi bloqueada era inadimplente.
O modelo precisa custar menos que aprovar todo mundo.

## 5. Fora do escopo
- Não decide sozinho: O bloqueio de emprestimo, apenas passa as analises de risco para o analista de credito decidir.
- Não usa dados reais de nenhum banco
