package Neri.inc.ControleFinanceiro.entity;

import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;

@Getter
@Setter
@Entity
@Table(name="tipoconta")

public class TipoConta {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_TpConta")
    private Long idTpConta;

    @Column(name = "descricao_Conta", length = 50)
    private String descricaoConta;

    @Column(name = "observacao_conta", length = 50)
    private String observacaoConta;
}
