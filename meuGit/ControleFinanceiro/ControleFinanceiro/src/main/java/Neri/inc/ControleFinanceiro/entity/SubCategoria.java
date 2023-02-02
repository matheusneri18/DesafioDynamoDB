package Neri.inc.ControleFinanceiro.entity;

import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;

@Getter
@Setter
@Entity
@Table(name="subcategoria")
public class SubCategoria {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_SubCategoria")
    private Long idSubCategoria;

    @ManyToOne
    @JoinColumn(name = "id_categoria",referencedColumnName = "id_categoria")
    private Categoria categoria;
    @Column(name = "descricao_SubCategoria")
    private String descricaoSubCategoria;

}
