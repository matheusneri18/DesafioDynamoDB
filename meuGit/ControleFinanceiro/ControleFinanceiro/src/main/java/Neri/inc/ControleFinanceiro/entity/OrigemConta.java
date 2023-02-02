package Neri.inc.ControleFinanceiro.entity;

import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;

@Getter
@Setter
@Entity
@Table(name="origemconta")
public class OrigemConta {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_OrigemConta")
    private Long idOrigemConta;

    @Column(name = "descricao_OrigemConta", length=50)
    private String descricaoOrigemConta;

    @Column(name = "observacaoOrigemConta", length=50)
    private String observacaoOrigemConta;
}
