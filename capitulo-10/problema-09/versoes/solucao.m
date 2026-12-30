%% Problema 10.9 - A Estrela Dupla Sirius

%% Dados
mA = 2.2; mB = 0.9; r = 19.9;   % massas em massas solares, r em UA

%% Cálculo
T = sqrt(r^3 / (mA + mB));
rA = mB / (mA + mB) * r;
rB = mA / (mA + mB) * r;

%% Resultado
fprintf('período          = %.1f anos\n', T);
fprintf('raio de Sirius A = %.2f UA\n', rA);
fprintf('raio de Sirius B = %.2f UA\n', rB);
