package Neri.inc.ControleFinanceiro.entity;

import Neri.inc.ControleFinanceiro.entity.enuns.StatusConta;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Getter
@Setter
@Entity
@Table(name="Conta")
public class Conta {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_Conta")
    private Long idConta;

    @OneToOne
    @JoinColumn(name = "id_tpConta")
    private TipoConta tpConta;

    @OneToOne
    @JoinColumn(name = "id_origemConta")
    private OrigemConta origemConta;

    @Column(name = "dataLcto")
    private LocalDateTime dataLcto;

    @Column(name = "saldoInicial")
    private BigDecimal saldoInicial;

    @Enumerated(EnumType.STRING)
    @Column(name = "descricao_statusConta", length = 50)
    private StatusConta statusConta;

}
