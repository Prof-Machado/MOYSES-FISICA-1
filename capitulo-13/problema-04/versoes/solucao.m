%% Problema 13.4 - Balanca no elevador

%% Dados
g = 9.8;
leituraNormal = 100;
leituraObservada = 85;

%% Calculo
a = (leituraObservada - leituraNormal)*g/leituraNormal;

%% Resultado
fprintf('a = %.2f m/s^2 (elevador freando ao subir)\n', a);
