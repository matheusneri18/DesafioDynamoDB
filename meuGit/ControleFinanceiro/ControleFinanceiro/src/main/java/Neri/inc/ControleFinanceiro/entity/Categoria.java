package Neri.inc.ControleFinanceiro.entity;

import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;

@Getter
@Setter
@Entity
@Table(name="categoria")

public class Categoria {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_Categoria")
    private Long idCategoria;

    @Column(name = "descricao_Categoria", length = 50)
    private String descricaoCategoria;

    @PrimaryKeyJoinColumn(name = "id_SubCategoria")
    @OneToOne
    private SubCategoria subCategoria;
}
