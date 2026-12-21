# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # O dummy fica antes do head. Assim o primeiro grupo não precisa de tratamento
        # especial: ele também tem um "nó anterior" ao qual será ligado.
        dummy = ListNode(0, head)

        # group_prev é o último nó do trecho que já está pronto (antes do grupo atual).
        group_prev = dummy

        while True:
            # 1) Achar o k-ésimo nó do grupo ANTES de mexer em qualquer ponteiro.
            #    Se faltarem nós, este é o resto da lista: fica como está.
            kth: ListNode | None = self._get_kth(group_prev, k)
            group_start = group_prev.next
            if kth is None or group_start is None:
                break

            # 2) Guardar o nó que vem DEPOIS do grupo. Ele será o "prev" inicial da inversão,
            #    então a cauda do grupo já sai apontando para o lugar certo (sem perder nós).
            group_next = kth.next

            # 3) Inverter exatamente os k nós do grupo (mesma inversão de sempre).
            #    Começamos com prev = group_next em vez de None.
            prev: Optional[ListNode] = group_next
            curr: Optional[ListNode] = group_start
            while curr and curr is not group_next:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            # 4) Ligar o grupo anterior ao novo começo do grupo (que é o kth).
            group_prev.next = kth

            # 5) group_start era o primeiro nó e agora é a CAUDA do grupo invertido.
            #    Ele vira o group_prev da próxima volta.
            group_prev = group_start

        return dummy.next

    def _get_kth(self, node: ListNode, k: int) -> Optional[ListNode]:
        """Anda k passos a partir de node. Devolve None se a lista acabar antes."""
        curr: Optional[ListNode] = node
        while curr and k > 0:
            curr = curr.next
            k -= 1
        return curr
        