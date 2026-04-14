🔍 Binary Search Algorithm

This is a simple Python project I created because I recently started getting into the cybersecurity field and analyzing log problems. I wanted to build a way to find items faster and more reliably than a random search, which perfectly demonstrates how the Binary Search algorithm works. You choose a number between 1 and 100, and the program finds it in a sorted list, showing exactly how many iterations it took to get there.

🧠 Why is Binary Search better than Random Search?

When analyzing large datasets, such as massive cybersecurity logs, efficiency is everything. 

* **Random Search** relies entirely on luck. You might guess the correct position right away, or it might take countless iterations (potentially checking the same wrong spot multiple times). 
* **Linear Search** (checking one by one) is reliable but slow. If you have 1,000,000 logs, it could take up to 1,000,000 checks to find your target.
* **Binary Search** is highly efficient because it uses a divide-and-conquer strategy on a **sorted list**. Every time it makes a check, it eliminates exactly half of the remaining possibilities. 

**The Math behind it:**
Because it halves the search space every time, its time complexity is $O(\log N)$. 
- For 100 items, Binary Search takes a **maximum of 7 steps**.
- For 1,000,000 items (like a massive log file), it takes a **maximum of 20 steps**! 

This guarantees a drastically faster and more reliable result compared to random guessing or linear scanning.

📋 About the Project

The program creates a list of numbers from 1 to 100 and asks the user for a target number. It uses the binary search algorithm to find the target by repeatedly dividing the search interval in half.

It includes basic error handling to ensure the user inputs a valid integer within the specified range.

🚀 How to Run
To run this project on your machine, you will need to have [Python](https://www.python.org/downloads/) installed.

Clone this repository or download the `.py` file containing the code.

Open your terminal (or command prompt).

Navigate to the folder where the file is saved.

Run the following command (replace `filename.py` with the name you gave your file):

------------------------------------------------------------------------------------------------------------------------------------------

 🔍 Algoritmo de Busca Binária

Este é um projeto simples em Python que criei porque recentemente comecei a me interessar muito pela área de cibersegurança e pela matéria de Logaritmo em matemática. Eu queria criar uma maneira de encontrar itens de forma mais rápida e confiável do que uma busca aleatória, o que demonstra perfeitamente como funciona o algoritmo de Busca Binária. Você escolhe um número entre 1 e 100, e o programa o encontra em uma lista ordenada, mostrando exatamente quantas iterações foram necessárias para chegar lá.

 🧠 Por que a Busca Binária é melhor que a Busca Aleatória?

Ao analisar grandes conjuntos de dados, como logs massivos de cibersegurança, eficiência é tudo. 

* **Busca Aleatória (Random Search):** Depende inteiramente da sorte. Você pode adivinhar a posição correta logo de cara, ou pode levar inúmeras iterações (potencialmente verificando o mesmo local errado várias vezes). 
* **Busca Linear (Linear Search):** (Verificando um por um) É confiável, mas muito lenta. Se você tiver 1.000.000 de logs, pode levar até 1.000.000 de verificações para encontrar o seu alvo.
* **Busca Binária (Binary Search):** É altamente eficiente porque utiliza uma estratégia de "dividir para conquistar" em uma **lista ordenada**. Cada vez que faz uma verificação, ela elimina exatamente a metade das possibilidades restantes. 

**A Matemática por trás disso:**
Como ela divide o espaço de busca pela metade a cada tentativa, sua complexidade de tempo é $O(\log N)$. 
- Para 100 itens, a Busca Binária leva um **máximo de 7 passos**.
- Para 1.000.000 de itens (como um arquivo de log gigante), ela leva um **máximo de 20 passos**! 

Isso garante um resultado drasticamente mais rápido e confiável em comparação com a adivinhação aleatória ou a varredura linear.

 📋 Sobre o Projeto

O programa cria uma lista de números de 1 a 100 e pede ao usuário um número alvo. Ele usa o algoritmo de busca binária para encontrar esse alvo dividindo repetidamente o intervalo de busca pela metade. 

O código também inclui um tratamento básico de erros para garantir que o usuário digite um número inteiro válido dentro do intervalo especificado.

 🚀 Como Executar

Para rodar este projeto na sua máquina, você precisará ter o [Python](https://www.python.org/downloads/) instalado.

1. Clone este repositório ou baixe o arquivo `.py` contendo o código.
2. Abra o seu terminal (ou prompt de comando).
3. Navegue até a pasta onde o arquivo está salvo.
4. Execute o seguinte comando (substitua `nome_do_arquivo.py` pelo nome que você deu ao seu arquivo):
