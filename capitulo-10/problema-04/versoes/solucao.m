%% Problema 10.4 - Escape a partir da Órbita Rasante

%% Dados
g = 9.8;        % aceleração da gravidade no planeta, m/s^2
R = 6.37e6;     % raio do planeta, m

%% Cálculo
v0 = sqrt(g * R);
ve = sqrt(2) * v0;

%% Resultado
fprintf('v0 = %.2f; v_esc = %.2f; acréscimo = %.2f km/s\n', v0/1e3, ve/1e3, (ve - v0)/1e3);
