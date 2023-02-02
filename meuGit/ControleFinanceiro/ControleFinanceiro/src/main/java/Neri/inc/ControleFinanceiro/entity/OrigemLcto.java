package Neri.inc.ControleFinanceiro.entity;

import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;

@Getter
@Setter
@Entity
@Table(name="origemlcto")
public class OrigemLcto {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_OrigemLcto")
    private Long idOrigemLcto;

    @Column(name = "descricaoOrigemLcto")
    private String descricaoOrigemLcto;

    @Column(name = "observacaoOrigemLcto")
    private String observacaOrigemLcto;
}
