import type { Usuario } from "./usuario"
import type { Vacinacao } from "./vacinacao"

export type CartaoVacinacao = {
    usuario: Usuario;
    vacinacoes: Vacinacao[];
}
