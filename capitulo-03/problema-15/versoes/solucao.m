%% Dados
g = 9.8; th = deg2rad(45);

%% Cálculo
v0 = g*2 / (2*sin(th));
A = v0^2*sin(2*th)/g;
H = (v0*sin(th))^2 / (2*g);

%% Resultado
fprintf('(b) v0 = %.2f m/s; (c) A = %.2f m; conferencia A/H = %.1f\n', v0, A, A/H);
