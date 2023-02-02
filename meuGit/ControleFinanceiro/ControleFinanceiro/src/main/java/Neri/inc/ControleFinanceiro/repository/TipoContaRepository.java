package Neri.inc.ControleFinanceiro.repository;

import Neri.inc.ControleFinanceiro.entity.TipoConta;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface TipoContaRepository extends JpaRepository<TipoConta, Long> {
}
