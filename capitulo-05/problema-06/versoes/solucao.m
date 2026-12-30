%% Problema 5.6 -- Duas Molas e um Peso
% Moyses Nussenzveig, Fisica Basica 1 (4a ed.)

%% Dados
l0 = 0.5;   % comprimento horizontal original das molas (m)
d = 0.15;   % deslocamento vertical do peso (m)
mg = 9.8;   % peso pendurado (N), massa unitaria

%% Calculo
L = hypot(l0, d);          % comprimento esticado de cada mola
dL = L - l0;                % deformacao
sen_alfa = d / L;           % seno do angulo com a horizontal

% Equilibrio vertical: mg = 2 k dL sen(alfa)
k = mg / (2 * dL * sen_alfa);

%% Resultado
fprintf('L = %.4f m, dL = %.4f m, sen = %.4f, k = %.0f N/m\n', L, dL, sen_alfa, k);
