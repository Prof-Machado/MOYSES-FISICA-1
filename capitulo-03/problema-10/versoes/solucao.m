%% Dados
g = 9.8; v0 = 7.0; X = 3.0; Y = 1.05;

%% Cálculo
k = g*X^2 / (2*v0^2);
Ts = sort(roots([k, -X, Y + k]));

%% Resultado
for T = Ts.'
    theta = atan(T);
    fprintf('theta = %.1f graus\n', rad2deg(theta));
end
