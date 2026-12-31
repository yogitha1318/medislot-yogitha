
import Navbar from "./components/Navbar";
import Footer from "./components/Footer";

function Layout({ children }) {
    return (
        <div className="page-layout">
            {/* Displays the navigation bar at the top. */}
            <Navbar />

            <main>
                {children}
                
            </main>

            <Footer />   
        </div>
    );
}

export default Layout;
