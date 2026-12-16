/* DatherX OS — presentación del instalador (Calamares)
 *
 * Calamares 3.3 exige la clave "slideshow" del branding.desc y que apunte a
 * un QML válido: con "none" abortaba con
 *   "Slideshow file /etc/calamares/branding/datherx/none does not exist".
 * Esta es la presentación que se ve mientras se instala.
 *
 * Ojo: el componente Presentation no pinta fondo; sin el Rectangle de abajo
 * la presentación salía en blanco (y el texto hueso quedaba invisible).
 */
import QtQuick 2.0;
import calamares.slideshow 1.0;

Presentation
{
    id: presentation

    /* Paleta de la distro: fondo ónix, texto hueso, títulos oro. */
    textColor: "#F2F0EB"
    titleColor: "#C9A227"
    fontFamily: "DejaVu Sans"

    /* Las diapositivas se dibujan encima de este rectángulo. */
    Rectangle {
        anchors.fill: parent
        color: "#0B0B0C"
    }

    function nextSlide() {
        presentation.goToNextSlide();
    }

    Timer {
        interval: 8000
        running: presentation.activatedInCalamares
        repeat: true
        onTriggered: nextSlide()
    }

    Slide {
        Image {
            id: logo
            source: "logo.png"
            width: 150
            height: 150
            fillMode: Image.PreserveAspectFit
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: parent.top
            anchors.topMargin: 36
        }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: logo.bottom
            anchors.topMargin: 28
            width: parent.width * 0.8
            horizontalAlignment: Text.Center
            wrapMode: Text.WordWrap
            color: "#F2F0EB"
            font.family: presentation.fontFamily
            font.pixelSize: 19
            text: qsTr("DatherX OS se está instalando en tu equipo.\n" +
                       "Sin telemetría, sin cuentas en línea y sin licencias por equipo.")
        }
    }

    Slide {
        centeredText: qsTr("Todo lo que hagas después queda en tu computadora. DatherX no manda nada a ningún servidor.")
    }

    Slide {
        centeredText: qsTr("El escritorio es ligero, en español de México y cómodo para la escuela.")
    }

    Slide {
        centeredText: qsTr("Al terminar, retira el USB y reinicia. Tu equipo arrancará solo con DatherX OS.")
    }

    Slide {
        centeredText: qsTr("Hecho en México. Libre, en español y sin licencias por equipo.")
    }

    function onActivate() {
        presentation.currentSlide = 0;
    }

    function onLeave() {
    }
}
