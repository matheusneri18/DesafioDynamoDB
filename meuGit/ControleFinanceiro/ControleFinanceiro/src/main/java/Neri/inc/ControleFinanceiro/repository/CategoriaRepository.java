package Neri.inc.ControleFinanceiro.repository;

import Neri.inc.ControleFinanceiro.entity.Categoria;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface CategoriaRepository extends JpaRepository<Categoria, Long> {
}
