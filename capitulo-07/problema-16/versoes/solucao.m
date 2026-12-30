%% Problema 7.16 - Carro em Potência Máxima

%% Dados
m = 1000.0; v0 = 10.0; P = 5e4; T = 8.0; dt = 1e-4;

%% Integração numérica (Euler): m dv/dt = P/v
v = v0;
n = round(T/dt);
for k = 1:n
    v = v + P/(m*v)*dt;
end

%% Fórmula fechada: (1/2)mv^2 - (1/2)mv0^2 = P*T
vf = sqrt(v0^2 + 2*P*T/m);

%% Resultado
fprintf('integração de m dv/dt = P/v: v = %.4f m/s; fórmula = %.4f m/s\n', v, vf);
