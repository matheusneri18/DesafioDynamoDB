package Neri.inc.ControleFinanceiro.repository;

import Neri.inc.ControleFinanceiro.entity.OrigemLcto;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface OrigemLctoRepository extends JpaRepository<OrigemLcto, Long> {
}
