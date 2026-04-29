from mininet.net import Mininet
from mininet.node import Controller
from mininet.cli import CLI
from mininet.log import setLogLevel

def run():
    # On définit explicitement un contrôleur par défaut
    net = Mininet(controller=Controller)
    
    print("*** Ajout du contrôleur")
    net.addController('c0')

    print("*** Création des hôtes")
    h1 = net.addHost('h1', ip='10.0.0.1')
    h2 = net.addHost('h2', ip='10.0.0.2')

    print("*** Création du switch")
    # On utilise OVS comme demandé 
    s1 = net.addSwitch('s1')

    print("*** Création des liens")
    net.addLink(h1, s1)
    net.addLink(h2, s1)

    print("*** Démarrage du réseau")
    net.start()
    
    print("*** Réseau prêt ! Tapez 'xterm h2' pour configurer le firewall.")
    CLI(net)
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    run()
