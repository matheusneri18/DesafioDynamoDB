package Neri.inc.ControleFinanceiro.entity;

import Neri.inc.ControleFinanceiro.entity.enuns.TipoLancamento;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;

import java.math.BigDecimal;
import java.time.LocalDateTime;

@Getter
@Setter
@Entity
@Table(name="Lancamento")
public class Lancamento {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_Lcto")
    private Long idLcto;

    @ManyToOne
    @JoinColumn(name = "id_conta",referencedColumnName = "id_conta")
    private Conta conta;

    @OneToOne
    @JoinColumn(name = "id_categoria")
    private Categoria categoria;

    @OneToOne
    @JoinColumn(name = "id_subcategoria")
    private SubCategoria subCategoria;

    @OneToOne
    @JoinColumn(name = "id_origemLcto")
    private OrigemLcto origemLcto;

    @Enumerated(EnumType.STRING)
    private TipoLancamento tipoLancamento;

    @Column(name = "data_Lcto")
    private LocalDateTime dataLcto;

    @Column(name = "valor_lcto")
    private BigDecimal valorLcto;

    @Column(name = "cota_lancemento")
    private BigDecimal cotaLancamento;
}
